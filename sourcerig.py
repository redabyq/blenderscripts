#Script for rerigging Source Charactersimport bpy
from mathutils import Vector
def connect_selected_bones_preserve_heads():
   
    obj = bpy.context.active_object
    if not obj or obj.type != 'ARMATURE':
        print("No active armature selected")
        return
    print("Started")

    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='EDIT')
    

    selected_bones = [bone for bone in obj.data.edit_bones if bone.select]
    bone_heads = {bone: bone.head.copy() for bone in selected_bones}
    
    if len(selected_bones) < 2:
        print("Please select at least 2 bones")
        return
    

    root_bones = []
    for bone in selected_bones:
        has_selected_parent = False
        parent = bone.parent
        while parent:
            if parent in selected_bones:
                has_selected_parent = True
                break
            parent = parent.parent
        
        if not has_selected_parent:
            root_bones.append(bone)
    

    ordered_bones = []
    
    def add_bones_recursive(bone):
        ordered_bones.append(bone)
        for child in bone.children:
            if child in selected_bones:
                add_bones_recursive(child)
    
    for root_bone in root_bones:
        add_bones_recursive(root_bone)
    

    for i in range(len(ordered_bones)):
        current_bone = ordered_bones[i]
        

        current_bone.head = bone_heads[current_bone]
        
        if i < len(ordered_bones) - 1:
            next_bone = ordered_bones[i + 1]
            

            next_bone.parent = current_bone
            next_bone.use_connect = True
            

            current_bone.tail = bone_heads[next_bone]
#        else:
#            print("Done")

#            direction = Vector((1, 0, 0))
#            current_bone.tail = current_bone.head + direction * 0.1
        last=ordered_bones[len(ordered_bones) - 1]
        direction = (current_bone.head - ordered_bones[i-1].head).normalized()
        last.tail =current_bone.head + direction * 2

    bpy.ops.object.mode_set(mode='OBJECT')
    print(f"Successfully connected {len(ordered_bones)} bones while preserving head positions")


connect_selected_bones_preserve_heads()
