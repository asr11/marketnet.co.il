(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/a11y', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'הגדרות נגישות' },
            el(TextControl, { label: 'תווית כפתור', value: props.attributes.buttonLabel || 'נגישות', onChange: function(v){ props.setAttributes({ buttonLabel: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'נגישות ת״י 5568 AA — ' + (props.attributes.buttonLabel || 'נגישות'))
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
